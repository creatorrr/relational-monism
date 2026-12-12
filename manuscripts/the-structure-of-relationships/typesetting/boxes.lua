local styles = {
  ["reading-box"] = "black",
  inset = "blue",
  explainer = "orange",
  notebook = "gray",
}

function Div(block)
  if not quarto.doc.is_format("pdf") then return nil end
  if block.classes:includes("art-plate") then
    block.content:insert(1, pandoc.RawBlock("latex", "\\begingroup\\captionsetup{justification=raggedleft,singlelinecheck=false}"))
    block.content:insert(pandoc.RawBlock("latex", "\\endgroup"))
    return block
  end
  local color
  for _, class in ipairs(block.classes) do
    if styles[class] then color = styles[class]; break end
  end
  if not color then return nil end

  -- Long tables need to retain their own page-breaking behavior.
  local has_table = false
  block:walk({ Table = function() has_table = true end })
  if has_table then return nil end

  block.content:insert(1, pandoc.RawBlock("latex", "\\begin{manuscriptbox}{" .. color .. "}"))
  block.content:insert(pandoc.RawBlock("latex", "\\end{manuscriptbox}"))
  return block
end
