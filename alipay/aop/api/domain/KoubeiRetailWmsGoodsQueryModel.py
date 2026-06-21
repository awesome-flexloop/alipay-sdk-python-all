#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperateContext import OperateContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsGoodsQueryModel(AlipayModel):
    biz_status: Optional[str] = None
    category_id: Optional[str] = None
    goods_code: Optional[str] = None
    goods_name: Optional[str] = None
    operate_context: Optional[OperateContext] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    producer_id: Optional[str] = None
    supplier_id: Optional[str] = None
