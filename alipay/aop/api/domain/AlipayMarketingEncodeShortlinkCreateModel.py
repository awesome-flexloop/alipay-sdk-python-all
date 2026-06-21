#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingEncodeShortlinkCreateModel(AlipayModel):
    biz_identifier: Optional[str] = None
    encode_url: Optional[str] = None
    timeout: Optional[str] = None
