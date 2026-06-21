#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GiftCodeDetail import GiftCodeDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftCodeGroupDetail(AlipayModel):
    gift_code_detail_list: Optional[List[GiftCodeDetail]] = None
    id: Optional[str] = None
