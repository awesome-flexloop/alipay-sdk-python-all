#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConvertedEventGrpDetail import ConvertedEventGrpDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetDetail(AlipayModel):
    asset: Optional[str] = None
    asset_name: Optional[str] = None
    converted_event_grp_detail_list: Optional[List[ConvertedEventGrpDetail]] = None
