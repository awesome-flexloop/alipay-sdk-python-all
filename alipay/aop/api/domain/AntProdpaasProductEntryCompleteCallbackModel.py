#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SupplierItemAttrField import SupplierItemAttrField
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntProdpaasProductEntryCompleteCallbackModel(AlipayModel):
    actual_qty: Optional[str] = None
    batch_no: Optional[str] = None
    entry_order_code: Optional[str] = None
    expire_date: Optional[str] = None
    extend_pros: Optional[List[SupplierItemAttrField]] = None
    item_code: Optional[str] = None
    out_biz_code: Optional[str] = None
    produce_code: Optional[str] = None
    product_date: Optional[str] = None
    remark: Optional[str] = None
    sn_list: Optional[str] = None
    status: Optional[str] = None
    warehouse_code: Optional[str] = None
