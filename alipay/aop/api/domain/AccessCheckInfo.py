#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AccessCheckItemInfo import AccessCheckItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccessCheckInfo(AlipayModel):
    access_check: Optional[str] = None
    check_item_info_list: Optional[List[AccessCheckItemInfo]] = None
