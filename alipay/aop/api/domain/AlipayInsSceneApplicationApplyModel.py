#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsObject import InsObject
from alipay.aop.api.domain.InsPerson import InsPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneApplicationApplyModel(AlipayModel):
    activity_id: Optional[str] = None
    applicant: Optional[InsPerson] = None
    bill_title: Optional[str] = None
    biz_data: Optional[str] = None
    csu_no: Optional[str] = None
    effect_start_time: Optional[str] = None
    ins_objects: Optional[List[InsObject]] = None
    insureds: Optional[List[InsPerson]] = None
    out_biz_no: Optional[str] = None
    period: Optional[str] = None
    premium: Optional[str] = None
    prod_code: Optional[str] = None
    recom_flow_no: Optional[str] = None
    source: Optional[str] = None
    stake_holders: Optional[List[InsPerson]] = None
    sum_insured: Optional[str] = None
