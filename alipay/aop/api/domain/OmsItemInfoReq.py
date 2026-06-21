#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OmsItemSkuInfoReq import OmsItemSkuInfoReq
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OmsItemInfoReq(AlipayModel):
    account_name: Optional[str] = None
    create_time: Optional[str] = None
    insurance: Optional[str] = None
    item_code: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    platform: Optional[str] = None
    sku_info_list: Optional[OmsItemSkuInfoReq] = None
    sku_list_v_2: Optional[List[OmsItemSkuInfoReq]] = None
    status: Optional[str] = None
    tag_code: Optional[str] = None
    tag_name: Optional[str] = None
    update_time: Optional[str] = None
