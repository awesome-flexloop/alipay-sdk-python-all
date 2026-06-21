#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalMedmsgArg import MedicalMedmsgArg
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMessageNotifyModel(AlipayModel):
    biz_type: Optional[str] = None
    expect_time: Optional[str] = None
    msg_arg_list: Optional[List[MedicalMedmsgArg]] = None
    out_msg_id: Optional[str] = None
    template_code: Optional[str] = None
    to_open_id: Optional[str] = None
    to_user_id: Optional[str] = None
