#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BenefitGradeConfig import BenefitGradeConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserNewbenefitModifyModel(AlipayModel):
    area_code: Optional[str] = None
    benefit_id: Optional[str] = None
    benefit_name: Optional[str] = None
    benefit_sub_title: Optional[str] = None
    description: Optional[str] = None
    eligible_grade_desc: Optional[str] = None
    end_dt: Optional[str] = None
    exchange_rule_ids: Optional[str] = None
    grade_config: Optional[List[BenefitGradeConfig]] = None
    icon_url: Optional[str] = None
    remove_grades: Optional[str] = None
    start_dt: Optional[str] = None
