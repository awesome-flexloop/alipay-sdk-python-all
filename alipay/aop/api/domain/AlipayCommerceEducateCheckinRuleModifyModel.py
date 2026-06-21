#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DormitoryConfig import DormitoryConfig
from alipay.aop.api.domain.VenueConfigModel import VenueConfigModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCheckinRuleModifyModel(AlipayModel):
    auth_activity_id: Optional[str] = None
    authentication_type: Optional[str] = None
    cheat_check: Optional[str] = None
    check_out_end_minutes: Optional[str] = None
    check_out_end_type: Optional[str] = None
    check_out_start_minutes: Optional[str] = None
    check_out_start_type: Optional[str] = None
    dormitory_config: Optional[DormitoryConfig] = None
    enable_check_in: Optional[str] = None
    enable_check_out: Optional[str] = None
    enable_status: Optional[str] = None
    end_minutes: Optional[str] = None
    end_time: Optional[str] = None
    end_type: Optional[str] = None
    frequency_type: Optional[str] = None
    inst_id: Optional[str] = None
    nfc_check: Optional[str] = None
    picture_check: Optional[str] = None
    place_check: Optional[str] = None
    place_id_list: Optional[str] = None
    radius: Optional[str] = None
    rule_id: Optional[str] = None
    rule_name: Optional[str] = None
    rule_type: Optional[str] = None
    start_minutes: Optional[str] = None
    start_time: Optional[str] = None
    start_type: Optional[str] = None
    venue_config: Optional[VenueConfigModel] = None
    week_day_list: Optional[str] = None
