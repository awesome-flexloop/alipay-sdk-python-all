#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ChannelBizData import ChannelBizData
from alipay.aop.api.domain.InsurancePeriod import InsurancePeriod
from alipay.aop.api.domain.InsurancePerson import InsurancePerson
from alipay.aop.api.domain.MobileDeviceInfo import MobileDeviceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneMobileScreenApplyModel(AlipayModel):
    applicant: Optional[InsurancePerson] = None
    channel: Optional[str] = None
    channel_biz_data: Optional[ChannelBizData] = None
    effective_start_time: Optional[str] = None
    insurance_period: Optional[InsurancePeriod] = None
    insured: Optional[InsurancePerson] = None
    mobile_device_info: Optional[MobileDeviceInfo] = None
    out_biz_no: Optional[str] = None
    premium: Optional[str] = None
    repair_type: Optional[str] = None
