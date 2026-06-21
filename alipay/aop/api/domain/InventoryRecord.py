#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InventoryRecord(AlipayModel):
    after_modify_lock_quantity: Optional[str] = None
    after_modify_quantity: Optional[str] = None
    batch_code: Optional[str] = None
    before_modify_lock_quantity: Optional[str] = None
    before_modify_quantity: Optional[str] = None
    diff_lock_quantity: Optional[str] = None
    diff_quantity: Optional[str] = None
    expire_date: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    goods_code: Optional[str] = None
    inventory_type: Optional[str] = None
    operate_type: Optional[str] = None
    out_biz_id: Optional[str] = None
    product_date: Optional[str] = None
    remark: Optional[str] = None
    warehouse_code: Optional[str] = None
