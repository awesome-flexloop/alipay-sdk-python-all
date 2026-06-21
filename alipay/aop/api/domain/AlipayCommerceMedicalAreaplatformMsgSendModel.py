#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalAreaPlatformMsgSendArg import MedicalAreaPlatformMsgSendArg
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalAreaplatformMsgSendModel(AlipayModel):
    hospital: Optional[str] = None
    hospital_id_type: Optional[str] = None
    hospital_register_id: Optional[str] = None
    msg_arg_list: Optional[List[MedicalAreaPlatformMsgSendArg]] = None
    out_msg_id: Optional[str] = None
    patient: Optional[str] = None
    template_code: Optional[str] = None
    user_card_no: Optional[str] = None
    user_card_type: Optional[str] = None
