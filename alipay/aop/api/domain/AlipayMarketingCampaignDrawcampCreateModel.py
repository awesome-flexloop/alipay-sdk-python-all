#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MpPrizeInfoModel import MpPrizeInfoModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignDrawcampCreateModel(AlipayModel):
    account_count: Optional[str] = None
    appid_count: Optional[str] = None
    award_count: Optional[str] = None
    award_rate: Optional[str] = None
    camp_code: Optional[str] = None
    camp_end_time: Optional[str] = None
    camp_name: Optional[str] = None
    camp_start_time: Optional[str] = None
    cert_rule_id: Optional[str] = None
    certification_count: Optional[str] = None
    crowd_rule_id: Optional[str] = None
    mobile_count: Optional[str] = None
    mpid: Optional[str] = None
    prize_list: Optional[List[MpPrizeInfoModel]] = None
    promo_rule_id: Optional[str] = None
    trigger_type: Optional[str] = None
    trigger_user_rule_id: Optional[str] = None
    user_rule_id: Optional[str] = None
