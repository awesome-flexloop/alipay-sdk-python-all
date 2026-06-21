#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.StoreInfoDTO import StoreInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScenePayBusinessParamDTO(AlipayModel):
    custom_params: Optional[str] = None
    hit_store_info: Optional[StoreInfoDTO] = None
    mall_cell_id: Optional[str] = None
    mall_cell_type: Optional[str] = None
    mall_id: Optional[str] = None
    mall_pid: Optional[str] = None
    plan_id: Optional[str] = None
    real_store_id: Optional[str] = None
    voucher_id: Optional[str] = None
