
// ===== 基础主数据 (Core Master Data) =====

// 1. 供应商/交易方表
// 用于统一管理所有收款方、付款方
Table vendors {
  id int [pk, increment] // 供应商或客户的唯一ID (主键)
  name str [unique, not null] // 供应商或客户的名称 (唯一且不能为空)
  contact_person str // 联系人姓名
  phone str // 联系电话
  description str // 备注信息
  created_at datetime // 记录创建时间
  updated_at datetime // 记录最后更新时间
}

// 2. 商品主表
// 用于管理需要追踪库存的商品的基础信息
Table products {
  id int [pk, increment] // 商品的唯一ID (主键)
  name str [unique, not null] // 商品名 (唯一且不能为空)
  cost_price float // 商品成本单价
  description str // 备注信息
  created_at datetime // 记录创建时间
  updated_at datetime // 记录最后更新时间
}


// ===== 库存管理 (Inventory Management) =====

// 3. 库存流水表
// 记录所有商品的入库和出库流水，是计算库存的唯一依据
Table inventory_transactions {
  id int [pk, increment] // 流水记录的唯一ID (主键)
  product_id int [not null] // 关联的商品ID (外键)
  quantity_change int [not null] // 增减数量 (正数代表入库, 负数代表出库)
  reason str // 增减原因 (例如: 采购入库, 销售出库, 库存盘点)
  transaction_date datetime // 增减业务发生的日期
  handler str // 经手人
  description str // 备注信息
  created_at datetime // 记录创建时间
  updated_at datetime // 记录最后更新时间
}


// ===== 财务与资产管理 (Finance & Asset Management) =====

// 4. 资产与支出项目表
// 用于记录所有购买的资产或发生的支出项目
Table assets {
  id int [pk, increment] // 资产或支出项目的唯一ID (主键)
  name str [not null] // 资产或支出项目名
  type str [not null] // 类型 (用于区分: '消耗品', '固定资产', '办公支出', '员工福利'等)
  purchase_date datetime // 购入日期
  unit_price float // 单价
  quantity int // 数量
  vendor_id int // 从哪个供应商购买 (外键)
  description str // 备注信息
  created_at datetime // 记录创建时间
  updated_at datetime // 记录最后更新时间
}

// 5. 财务流水总账
// 记录公司所有的资金流动，是财务计算的核心
Table financial_transactions {
  id int [pk, increment] // 财务流水的唯一ID (主键)
  transaction_date datetime [not null] // 交易发生的日期
  description str [not null] // 交易描述 (例如: 销售商品A, 采购办公用品)
  amount float [not null] // 核心字段: 交易金额 (正数代表收入, 负数代表支出)
  category str // 交易分类 (例如: '销售收入', '采购支出', '工资发放')
  vendor_id int // 关联的交易方ID (收入来源或支出对象，外键)
  asset_id int [null] // [关键关联] 如果这笔支出是用于购买资产, 则关联到 assets 表对应的记录 (外键, 可为空)
  created_at datetime // 记录创建时间
  updated_at datetime // 记录最后更新时间
}


// ===== 商品成本管理 (Product Costing) =====

// 6. 成本构成项
// 这是物料/服务的主数据表，定义了构成产品的所有可能元素
Table cost_components {
  id int [pk, increment] // 成本项的唯一ID
  name str [unique, not null] // 成本项名称 (例如: A型帆布, B型拉链, 印刷服务费)
  type str // 成本类型 (例如: '原材料', '人工', '服务')
  unit_price float // 此项目的标准采购单价
  vendor_id int // 关联的供应商ID
  description str // 备注
}

// 7. 商品物料清单 (Bill of Materials)
// 这是产品的"配方"表，定义了制作一个单位的成品需要哪些成本项，以及各需要多少
Table product_bom {
  id int [pk, increment] // 关系ID
  product_id int [not null] // 关联的商品ID
  component_id int [not null] // 关联的成本项ID
  quantity_per_unit float [not null] // 每单位成品所需此项的数量 (例如: 每件衣服需要1.5米布料)
}

// 8. 生产批次表
// 这是生产记录表，记录每一次生产的投入和产出
Table production_batches {
  id int [pk, increment] // 批次的唯一ID
  product_id int [not null] // 生产的商品ID
  production_date datetime // 生产日期
  quantity_produced int // 本次生产的合格品数量
  quantity_defective int // 本次生产的不良品数量
  internal_use_quantity int // 生产后用于非销售消耗的数量 (例如: 样品, 赠品)
}


// ===== 宣传推广管理 (Marketing & Promotion) =====

// 9. 推流推广记录
Table promotions {
  id int [pk, increment] // 记录的唯一ID
  product_id int // 关联推广的商品ID
  platform str [not null] // 推广平台 (例如: 微博, 小红书)
  promotion_date datetime // 推广时间
  cost_amount float // 本次推广消耗的金额
  content_details str // 推广内容 (文字描述或截图链接)
  results str // 效果记录
}

// 10. 约拍/网红营销
Table influencer_campaigns {
  id int [pk, increment] // 记录的唯一ID
  product_id int // 关联的商品ID
  influencer_name str [not null] // 合作的博主/网红名
  campaign_date datetime // 约拍/合作日期
  cash_cost float // 支付的现金成本
  product_cost float // 作为成本送出的商品价值
  results_url str // 成果链接 (例如: 图片、视频的网盘地址)
  description str // 备注
}


// ===== 表关系定义 (Relationship Definitions) =====
// 定义了表与表之间的数据关联，确保了数据的完整性和一致性

// 库存管理关系
Ref: inventory_transactions.product_id > products.id // 库存流水关联商品：一条库存流水记录必须属于一个商品

// 财务与资产关系
Ref: assets.vendor_id > vendors.id // 资产采购自供应商：一项资产通常从一个供应商处购买
Ref: financial_transactions.vendor_id > vendors.id // 财务流水关联交易方：一笔财务流水会有一个交易对象(供应商/客户)
Ref: financial_transactions.asset_id > assets.id // 财务支出流水关联到具体采购的资产：将钱的去向(财务)和物的来源(资产)关联起来

// 成本核算关系
Ref: cost_components.vendor_id > vendors.id // 成本项关联供应商：一个成本项（原材料/服务）从一个供应商处采购
Ref: product_bom.product_id > products.id // 物料清单关联商品：一条物料清单（BOM）记录属于一个特定的最终商品
Ref: product_bom.component_id > cost_components.id // 物料清单关联成本项：一条物料清单（BOM）记录指向一个特定的成本构成项（原材料/服务）
Ref: production_batches.product_id > products.id // 生产批次关联商品：一个生产批次只生产一种商品

// 宣传推广关系
Ref: promotions.product_id > products.id // 推广记录关联商品：一条推广记录可以针对某一个商品进行
Ref: influencer_campaigns.product_id > products.id // 约拍记录关联商品：一次约拍合作通常是为了推广某一个商品
