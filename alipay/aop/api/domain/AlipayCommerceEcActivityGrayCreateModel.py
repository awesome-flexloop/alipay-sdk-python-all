#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcActivityGrayCreateModel(AlipayModel):
    activity_id: Optional[str] = None
    ant_shop_id: Optional[str] = None
    gray_account_list: Optional[str] = None
