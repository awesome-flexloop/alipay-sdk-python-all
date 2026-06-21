#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubRankTabFilterConfig(AlipayModel):
    min_version_code: Optional[str] = None
    rank_data_type: Optional[str] = None
    title: Optional[str] = None
    winter_eval: Optional[str] = None
