#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AIChatAttribute import AIChatAttribute
from alipay.aop.api.domain.AttachGood import AttachGood
from alipay.aop.api.domain.TasteMethod import TasteMethod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuStateDetail(AlipayModel):
    account: Optional[str] = None
    attach_list: Optional[List[AttachGood]] = None
    attach_multiple: Optional[str] = None
    attributes: Optional[List[AIChatAttribute]] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    price: Optional[str] = None
    recommend: Optional[str] = None
    taste_methods: Optional[List[TasteMethod]] = None
