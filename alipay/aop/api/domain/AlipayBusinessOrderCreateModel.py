#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ControlInfo import ControlInfo
from alipay.aop.api.domain.EnvInfo import EnvInfo
from alipay.aop.api.domain.ItemDetail import ItemDetail
from alipay.aop.api.domain.MarketingSelectionInfo import MarketingSelectionInfo
from alipay.aop.api.domain.UserIdentity import UserIdentity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessOrderCreateModel(AlipayModel):
    buyer_identity: Optional[UserIdentity] = None
    control_info: Optional[ControlInfo] = None
    env_info: Optional[EnvInfo] = None
    item_list: Optional[List[ItemDetail]] = None
    merchant_order_no: Optional[str] = None
    order_amount: Optional[str] = None
    selected_marketing: Optional[MarketingSelectionInfo] = None
    seller_identity: Optional[UserIdentity] = None
    title: Optional[str] = None
