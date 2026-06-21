#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicTemplateMessageIndustryModifyModel(AlipayModel):
    primary_industry_code: Optional[str] = None
    primary_industry_name: Optional[str] = None
    secondary_industry_code: Optional[str] = None
    secondary_industry_name: Optional[str] = None
