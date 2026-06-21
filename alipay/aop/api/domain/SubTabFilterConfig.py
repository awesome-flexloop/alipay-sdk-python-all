#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubRankTabFilterConfig import SubRankTabFilterConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubTabFilterConfig(AlipayModel):
    min_version_code: Optional[str] = None
    rank_data_type: Optional[str] = None
    sub_rank_type_list: Optional[List[SubRankTabFilterConfig]] = None
    title: Optional[str] = None
    winter_eval: Optional[str] = None
