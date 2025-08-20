local M = {}

local function ipynb_to_py(bufnr)
  local name = vim.api.nvim_buf_get_name(bufnr)
  if not name:match("%.ipynb$") then return end

  local py_name = name:gsub("%.ipynb$", ".py")
  local script_path = vim.fn.expand(vim.fn.stdpath("config") .. "/../scripts/nb_sync.py")

  local result = vim.fn.system({"python3", script_path, "to-py", name, py_name})
  if vim.v.shell_error ~= 0 then
    vim.notify("nb_sync.py failed: " .. result, vim.log.levels.ERROR)
    return
  end

  vim.schedule(function()
    vim.cmd("edit " .. py_name)
  end)
end

local function py_to_ipynb(bufnr)
  local name = vim.api.nvim_buf_get_name(bufnr)
  if not name:match("%.py$") then return end

  local ipynb_name = name:gsub("%.py$", ".ipynb")
  if vim.fn.filereadable(ipynb_name) == 1 then
    local script_path = vim.fn.expand(vim.fn.stdpath("config") .. "/../scripts/nb_sync.py")
    local result = vim.fn.system({"python3", script_path, "to-ipynb", name, ipynb_name})
    if vim.v.shell_error ~= 0 then
      vim.notify("nb_sync.py failed: " .. result, vim.log.levels.ERROR)
    end
  end
end

function M.setup()
  vim.api.nvim_create_autocmd("BufReadPost", {
    pattern = "*.ipynb",
    callback = function(args) ipynb_to_py(args.buf) end
  })

  vim.api.nvim_create_autocmd("BufWritePost", {
    pattern = "*.py",
    callback = function(args) py_to_ipynb(args.buf) end
  })
end

return M

