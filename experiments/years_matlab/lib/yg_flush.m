function yg_flush()
%YG_FLUSH  Writes the buffered screen output at once in GNU Octave, where the log of a background run would
%   otherwise lag behind; MATLAB writes its output unbuffered and needs nothing.
    if exist('OCTAVE_VERSION', 'builtin') ~= 0
        fflush(stdout);
    end
end
