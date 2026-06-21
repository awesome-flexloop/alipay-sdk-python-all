#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SealRequestInfo import SealRequestInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SealPageInfo(AlipayModel):
    page_index: Optional[str] = None
    seal_request_info: Optional[SealRequestInfo] = None
