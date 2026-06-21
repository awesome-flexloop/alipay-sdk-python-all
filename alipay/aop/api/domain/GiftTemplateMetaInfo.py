#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftTemplateMetaInfo(AlipayModel):
    link: Optional[str] = None
    memo: Optional[str] = None
    type: Optional[str] = None
