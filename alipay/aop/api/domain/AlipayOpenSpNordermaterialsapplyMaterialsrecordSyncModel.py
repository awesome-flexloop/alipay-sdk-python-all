#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CallBackMaterialsInfo import CallBackMaterialsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNordermaterialsapplyMaterialsrecordSyncModel(AlipayModel):
    apply_id: Optional[str] = None
    area: Optional[str] = None
    city: Optional[str] = None
    detail_address: Optional[str] = None
    file_id_list: Optional[str] = None
    materials_info: Optional[List[CallBackMaterialsInfo]] = None
    merchant_name: Optional[str] = None
    order_app_id: Optional[str] = None
    province: Optional[str] = None
    rebate_pid: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    shop_order_no: Optional[str] = None
