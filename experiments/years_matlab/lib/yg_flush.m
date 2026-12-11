function yg_flush()
%YG_FLUSH  Flushes the screen output in GNU Octave, so that the log of a background run does not lag
%   behind. MATLAB does not buffer its output.
    if exist('OCTAVE_VERSION', 'builtin') ~= 0
        fflush(stdout);
    end
end
