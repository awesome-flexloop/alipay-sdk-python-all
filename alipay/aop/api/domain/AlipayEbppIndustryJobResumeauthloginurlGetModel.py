#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryJobResumeauthloginurlGetModel(AlipayModel):
    out_biz_no: Optional[str] = None
    return_complete_url: Optional[str] = None
    template_id: Optional[str] = None
