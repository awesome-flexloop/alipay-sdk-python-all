#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiSceneprodBenefitCreateModel(AlipayModel):
    benefit_channel: Optional[str] = None
    benefit_name: Optional[str] = None
    benefit_type: Optional[str] = None
    biz_scene: Optional[str] = None
    budget: Optional[str] = None
    end_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    seller_id: Optional[str] = None
    send_count: Optional[str] = None
    start_time: Optional[str] = None
