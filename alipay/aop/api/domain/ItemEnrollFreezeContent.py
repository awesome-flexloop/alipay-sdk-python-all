#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TipsAndUrl import TipsAndUrl
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemEnrollFreezeContent(AlipayModel):
    in_live: Optional[str] = None
    item_enroll_flag: Optional[str] = None
    no_edit_key_list: Optional[str] = None
    no_edit_tip_list: Optional[str] = None
    tips_and_urls: Optional[List[TipsAndUrl]] = None
