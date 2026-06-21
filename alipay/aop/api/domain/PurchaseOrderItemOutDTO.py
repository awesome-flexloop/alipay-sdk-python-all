#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PurchaseOrderItemOutDTO(AlipayModel):
    address_ext: Optional[str] = None
    address_id: Optional[str] = None
    address_info: Optional[str] = None
    biz_type: Optional[str] = None
    category_code: Optional[str] = None
    category_use: Optional[str] = None
    currency: Optional[str] = None
    data_source: Optional[str] = None
    demander: Optional[str] = None
    exchange_rate: Optional[str] = None
    ext_object: Optional[str] = None
    goods_quotation_id: Optional[str] = None
    id: Optional[str] = None
    incoterm: Optional[str] = None
    invoice_amount: Optional[str] = None
    is_detail_by_asset_management: Optional[str] = None
    is_po_by_detail: Optional[str] = None
    item_description: Optional[str] = None
    item_name: Optional[str] = None
    line_num: Optional[str] = None
    modified_category_code: Optional[str] = None
    need_by_date_end: Optional[str] = None
    need_by_date_start: Optional[str] = None
    order_type: Optional[str] = None
    origin_tax_amount: Optional[str] = None
    origin_tax_unit_price: Optional[str] = None
    pr_item_number: Optional[str] = None
    pr_number: Optional[str] = None
    product_id: Optional[str] = None
    project_number: Optional[str] = None
    purchase_order_id: Optional[str] = None
    quantity: Optional[str] = None
    quantity_received: Optional[str] = None
    quotation_item_number: Optional[str] = None
    received: Optional[str] = None
    receiver: Optional[str] = None
    sku_id: Optional[str] = None
    specification: Optional[str] = None
    sr_number: Optional[str] = None
    status: Optional[str] = None
    tax_amount: Optional[str] = None
    tax_code: Optional[str] = None
    tax_code_desc: Optional[str] = None
    tax_rate: Optional[str] = None
    tax_unit_price: Optional[str] = None
    uom: Optional[str] = None
