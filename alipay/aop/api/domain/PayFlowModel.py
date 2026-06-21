#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PayFlowShopInfoModel import PayFlowShopInfoModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayFlowModel(AlipayModel):
    is_effective: Optional[str] = None
    shop_list: Optional[List[PayFlowShopInfoModel]] = None
    shop_num: Optional[str] = None
