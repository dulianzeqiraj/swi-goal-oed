function [A, B, dA, dB] = vt_model(th, kind, A0, B0)
%VT_MODEL  Physical model classes with pumping as a forcing.
%   phys4: th = (beta_q, a_Xh, a_XX, a_Xc), B(2) = -th1, A(3,2) = -th2, A(3,3) = th3, A(3,4) = th4.
%   phys8: also A(2,2) = th5, A(2,1) = th6, A(4,3) = th7, A(4,4) = th8.
%   The other entries are those of A0, B0. dA{j}, dB{j}: derivatives with respect to th(j) (constant).
    A = A0; B = B0;
    np = numel(th);
    B(2) = -th(1); A(3, 2) = -th(2); A(3, 3) = th(3); A(3, 4) = th(4);
    if strcmp(kind, 'phys8')
        A(2, 2) = th(5); A(2, 1) = th(6); A(4, 3) = th(7); A(4, 4) = th(8);
    elseif ~strcmp(kind, 'phys4')
        error('vt_model: unknown class %s', kind);
    end
    if nargout > 2
        n = size(A, 1);
        dA = repmat({zeros(n)}, 1, np); dB = repmat({zeros(n, 1)}, 1, np);
        dB{1}(2) = -1; dA{2}(3, 2) = -1; dA{3}(3, 3) = 1; dA{4}(3, 4) = 1;
        if np == 8
            dA{5}(2, 2) = 1; dA{6}(2, 1) = 1; dA{7}(4, 3) = 1; dA{8}(4, 4) = 1;
        end
    end
end
