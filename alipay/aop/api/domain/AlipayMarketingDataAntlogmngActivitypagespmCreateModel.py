#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingDataAntlogmngActivitypagespmCreateModel(AlipayModel):
    activity_id: Optional[str] = None
    owner: Optional[str] = None
    spma: Optional[str] = None
    spmb: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None
