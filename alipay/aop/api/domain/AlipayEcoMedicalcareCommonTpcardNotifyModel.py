#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalSvTpCardActionInfo import MedicalSvTpCardActionInfo
from alipay.aop.api.domain.MedicalSvTpCardBodyInfo import MedicalSvTpCardBodyInfo
from alipay.aop.api.domain.MedicalSvTpCardHeadInfo import MedicalSvTpCardHeadInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMedicalcareCommonTpcardNotifyModel(AlipayModel):
    action_info: Optional[List[MedicalSvTpCardActionInfo]] = None
    body_info: Optional[List[MedicalSvTpCardBodyInfo]] = None
    extend_params: Optional[str] = None
    header_info: Optional[MedicalSvTpCardHeadInfo] = None
    notify_time: Optional[str] = None
    operate: Optional[str] = None
    template_code: Optional[str] = None
    third_no: Optional[str] = None
    user_id: Optional[str] = None
