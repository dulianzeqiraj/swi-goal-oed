function pr_json(file, R)
%PR_JSON  Writes the struct R to a JSON file (jsonencode of MATLAB R2016b+ and GNU Octave 7+).
    fid = fopen(file, 'w');
    if fid < 0, error('pr_json: cannot open %s', file); end
    fprintf(fid, '%s\n', jsonencode(R));
    fclose(fid);
end
