#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalMedmsgArg import MedicalMedmsgArg
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedmsgSendModel(AlipayModel):
    biz_type: Optional[str] = None
    expect_time: Optional[str] = None
    msg_arg_list: Optional[List[MedicalMedmsgArg]] = None
    msg_channel: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_msg_id: Optional[str] = None
    template_code: Optional[str] = None
    to_open_id: Optional[str] = None
    to_user_id: Optional[str] = None
