#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperateContext import OperateContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsInventoryrecordQueryModel(AlipayModel):
    batch_code: Optional[str] = None
    end_time: Optional[str] = None
    goods_code: Optional[str] = None
    inventory_type: Optional[str] = None
    operate_context: Optional[OperateContext] = None
    operate_type: Optional[str] = None
    out_biz_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    start_time: Optional[str] = None
    warehouse_code: Optional[str] = None
