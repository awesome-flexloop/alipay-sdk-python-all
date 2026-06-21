#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniTemplateMarketingCreateModel(AlipayModel):
    activity_id: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    template_ids: Optional[str] = None
    title: Optional[str] = None
