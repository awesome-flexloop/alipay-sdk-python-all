#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserBenefitEditModel(AlipayModel):
    benefit_area_code: Optional[str] = None
    benefit_icon_url: Optional[str] = None
    benefit_id: Optional[str] = None
    benefit_name: Optional[str] = None
    benefit_name_as_area_subtitle: Optional[str] = None
    benefit_page_url: Optional[str] = None
    benefit_point: Optional[str] = None
    benefit_rec_biz_id: Optional[str] = None
    benefit_rec_type: Optional[str] = None
    benefit_subtitle: Optional[str] = None
    camp_id: Optional[str] = None
    eligible_grade: Optional[str] = None
    end_time: Optional[str] = None
    exchange_rule_ids: Optional[str] = None
    grade_discount: Optional[str] = None
    start_time: Optional[str] = None
