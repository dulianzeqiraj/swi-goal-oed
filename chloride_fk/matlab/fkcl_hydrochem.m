function H = fkcl_hydrochem(C, D)
%FKCL_HYDROCHEM  Seawater fractions and ion-exchange indicators of the four analyses.
%
%   H = FKCL_HYDROCHEM(C, D) uses the conservative mixing of the freshest sample
%   (well 193) with Adriatic seawater (standard seawater scaled to S = 38.3):
%       f       = (Cl - Cl_f) / (Cl_sw - Cl_f)                       seawater fraction
%       dX      = X_obs - [X_f + f (X_sw - X_f)]   in meq/L          ion-exchange deviation
%       Na/Cl   molar ratio (seawater 0.86)
%       Revelle = Cl / HCO3 in meq/L (Revelle 1941)
%       BEX     = Na + K + Mg - 1.0716 Cl in meq/L (Stuyfzand): < 0 salinization, > 0 freshening
%   and the chloride trend of wells 341 and 503 (1984-2001).
%
%   The fresh end-member is rich in magnesium (well 193: Mg 2.02 meq/L, BEX +2.45 meq/L), so its
%   conservative mixtures with seawater have a positive BEX as well, and the sign of BEX alone
%   does not show freshening here. The indices are therefore also given for the mixture that has
%   the chloride of the sample, and as the difference from it:
%       BEX_mix   = BEX of [X_f + f (X_sw - X_f)]           the mixing line, (1 - f) BEX_f + f BEX_sw
%       dBEX      = BEX - BEX_mix = dNa + dK + dMg          what the sample adds to the mixture (dCl = 0)
%       BEXD      = Na + K - 0.8768 Cl in meq/L             Stuyfzand (2008): the index without magnesium
%       BEXD_mix, dBEXD = BEXD - BEXD_mix = dNa + dK        the same for BEXD
%       gX        = X - X_f in meq/L                        gain over well 193, X = Na, K, Mg, Ca, Cl, SO4, HCO3
%       gNaCl     = gNa / gCl                               molar ratio of the sodium and the chloride gained
%   dBEX and dBEXD do not depend on the coefficients 1.0716 and 0.8768, because the mixture has the
%   chloride of the sample. Stuyfzand (2008) prefers BEXD for dolomitic aquifers, where magnesium
%   comes from the rock; the seawater end-member used here has (Na + K)/Cl = 0.8778. Neither index
%   separates freshening from NaCl of non-marine origin: 1 meq/L of dissolved NaCl lowers BEX by
%   0.0716 meq/L and raises BEXD by 0.1232 meq/L. The gain shows which salt was added: seawater
%   brings Mg, SO4, Ca and K with the chloride, NaCl does not.
%   The state of each analysis (H.class, the last column of Table 3) follows the sign of dBEXD, the
%   sodium deviation from mixing: a deficit is salinization, an excess is freshening or NaCl of
%   non-marine origin, which the major ions cannot tell apart.
%   Same formulas as python/fkcl_hydrochem.py.
%
%   FKCL_HYDROCHEM() and FKCL_HYDROCHEM(C, D) without an output argument print the table that
%   python/fkcl_hydrochem.py prints. C and D default to FKCL_CONFIG and FKCL_READ_DATA(C).

    if nargin < 1, C = fkcl_config(); end
    if nargin < 2, D = fkcl_read_data(C); end
    sw = struct();
    fn = fieldnames(C.sw35);
    for q = 1:numel(fn), sw.(fn{q}) = C.sw35.(fn{q}) * C.S_adr / 35 * C.rho_sw; end
    ch = D.chem;
    ifr = find(strcmp(ch.well, '193'));
    meq = @(ion, mg) mg / C.molar.(ion) * C.charge.(ion);
    n = numel(ch.well);
    H.well = ch.well; H.position = ch.position; H.sw = sw;
    H.f = (ch.Cl - ch.Cl(ifr)) / (sw.Cl - ch.Cl(ifr));
    ions = {'Na', 'Ca', 'Mg', 'K', 'SO4'};
    for q = 1:numel(ions)
        ion = ions{q};
        mix = ch.(ion)(ifr) + H.f * (sw.(ion) - ch.(ion)(ifr));
        H.(['d' ion]) = meq(ion, ch.(ion)) - meq(ion, mix);
    end
    H.NaCl = (ch.Na / C.molar.Na) ./ (ch.Cl / C.molar.Cl);
    H.revelle = meq('Cl', ch.Cl) ./ meq('HCO3', ch.HCO3);
    H.BEX = meq('Na', ch.Na) + meq('K', ch.K) + meq('Mg', ch.Mg) - 1.0716 * meq('Cl', ch.Cl);
    % the same indices on the mixing line, and the gain of each analysis over well 193
    H.gain_ions = {'Na', 'K', 'Mg', 'Ca', 'Cl', 'SO4', 'HCO3'};
    mixq = struct();                                   % the mixture with the chloride of the sample, meq/L
    for q = 1:numel(H.gain_ions)
        ion = H.gain_ions{q};
        mixq.(ion) = meq(ion, ch.(ion)(ifr) + H.f * (sw.(ion) - ch.(ion)(ifr)));
        H.(['g' ion]) = meq(ion, ch.(ion)) - meq(ion, ch.(ion)(ifr));
    end
    H.BEXD_coef = 0.8768;                              % Stuyfzand (2008)
    H.BEX_mix = mixq.Na + mixq.K + mixq.Mg - 1.0716 * mixq.Cl;
    H.dBEX = H.BEX - H.BEX_mix;
    H.BEXD = meq('Na', ch.Na) + meq('K', ch.K) - H.BEXD_coef * meq('Cl', ch.Cl);
    H.BEXD_mix = mixq.Na + mixq.K - H.BEXD_coef * mixq.Cl;
    H.dBEXD = H.BEXD - H.BEXD_mix;
    H.gNaCl = nan(n, 1);                               % undefined for well 193
    nz = H.gCl ~= 0; H.gNaCl(nz) = H.gNa(nz) ./ H.gCl(nz);
    H.TDS = ch.TDS; H.Cl = ch.Cl; H.sw_pct_source = ch.sw_pct;
    H.class = cell(n, 1);
    for k = 1:n
        if H.f(k) < 1e-6, H.class{k} = 'fresh end-member';
        elseif H.dBEXD(k) < 0, H.class{k} = 'salinization';
        else, H.class{k} = 'sodium excess: freshening or non-marine NaCl';
        end
    end
    % chloride trend
    H.trend = D.trend;
    H.trend.rate = (D.trend.Cl(:, end) - D.trend.Cl(:, 1)) / (D.trend.years(end) - D.trend.years(1));
    if nargout == 0, report(H); clear H; end
end

function report(H)
% The table that python/fkcl_hydrochem.py prints (same format).
    n = numel(H.well);
    for k = 1:n
        fprintf('%s: f = %.2f %%, BEX = %+.2f meq/L\n', H.well{k}, 100 * H.f(k), H.BEX(k));
    end
    fprintf(['indices of each analysis and of the conservative mixture with the same chloride, meq/L ' ...
             '(BEXD = Na + K - %.4f Cl)\n'], H.BEXD_coef);
    fprintf('well     BEX     mix    diff |    BEXD     mix    diff\n');
    for k = 1:n
        fprintf('%-4s %+7.2f %+7.2f %+7.2f | %+7.2f %+7.2f %+7.2f\n', H.well{k}, H.BEX(k), H.BEX_mix(k), H.dBEX(k), ...
                H.BEXD(k), H.BEXD_mix(k), H.dBEXD(k));
    end
    fprintf('gain over well 193, meq/L, and molar Na/Cl of the gain\n');
    fprintf('well      Na       K      Mg      Ca      Cl     SO4    HCO3   Na/Cl\n');
    for k = 1:n
        if ~isnan(H.gNaCl(k))
            g = cellfun(@(ion) H.(['g' ion])(k), H.gain_ions);
            fprintf('%-4s%s %7.2f\n', H.well{k}, sprintf(' %+7.2f', g), H.gNaCl(k));
        end
    end
end
