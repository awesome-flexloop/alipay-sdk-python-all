#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingSearchcodeCreateModel(AlipayModel):
    biz_linked_id: Optional[str] = None
    biz_type: Optional[str] = None
    desc: Optional[str] = None
    timeout: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None
