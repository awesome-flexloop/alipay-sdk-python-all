#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CampaignExtInfo import CampaignExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDataCampaignCreateModel(AlipayModel):
    award_name: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[str] = None
    limit_product: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_pid: Optional[str] = None
    milestone_list: Optional[str] = None
    periodic_total_num: Optional[str] = None
    push_unit: Optional[str] = None
    push_unit_name: Optional[str] = None
    recall_rule: Optional[CampaignExtInfo] = None
    start_time: Optional[str] = None
