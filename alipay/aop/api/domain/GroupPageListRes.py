#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupPageListRes(AlipayModel):
    bid_type: Optional[str] = None
    boost_budget: Optional[str] = None
    boost_end_date: Optional[str] = None
    boost_id: Optional[str] = None
    boost_start_date: Optional[str] = None
    charge_type: Optional[str] = None
    gmt_modified: Optional[str] = None
    group_budget: Optional[str] = None
    group_charge: Optional[str] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    group_status: Optional[str] = None
    market_target_code: Optional[str] = None
    market_target_name: Optional[str] = None
    new_target_roi: Optional[str] = None
    one_boost_status: Optional[str] = None
    plan_id: Optional[str] = None
    plan_name: Optional[str] = None
    principal_id: Optional[str] = None
    scene_code: Optional[str] = None
    target_cpa: Optional[str] = None
    target_roi: Optional[str] = None
