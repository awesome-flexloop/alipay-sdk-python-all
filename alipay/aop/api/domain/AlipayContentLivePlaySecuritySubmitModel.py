#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LivePlaySecurityPocketInfo import LivePlaySecurityPocketInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLivePlaySecuritySubmitModel(AlipayModel):
    alipay_live_id: Optional[str] = None
    domain: Optional[str] = None
    out_biz_id: Optional[str] = None
    pocket_item_list: Optional[List[LivePlaySecurityPocketInfo]] = None
