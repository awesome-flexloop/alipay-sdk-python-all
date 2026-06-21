#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishVirtualCatetorySimplifyInfo import KbdishVirtualCatetorySimplifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishVirtualShopSimplifyInfo(AlipayModel):
    catetory_list: Optional[List[KbdishVirtualCatetorySimplifyInfo]] = None
    out_shop_id: Optional[str] = None
    shop_id: Optional[str] = None
