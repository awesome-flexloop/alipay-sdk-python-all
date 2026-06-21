#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CrowdSelectTagOpenRequest import CrowdSelectTagOpenRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingQipanCrowdwithtagCreateModel(AlipayModel):
    apply_channel_list: Optional[str] = None
    crowd_desc: Optional[str] = None
    crowd_id: Optional[str] = None
    crowd_name: Optional[str] = None
    hidden: Optional[str] = None
    select_tag_list: Optional[List[CrowdSelectTagOpenRequest]] = None
