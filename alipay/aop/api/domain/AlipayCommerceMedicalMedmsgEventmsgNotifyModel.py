#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalMedmsgArg import MedicalMedmsgArg
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedmsgEventmsgNotifyModel(AlipayModel):
    biz_id: Optional[str] = None
    biz_source: Optional[str] = None
    event_type: Optional[str] = None
    medical_medmsg_arg: Optional[List[MedicalMedmsgArg]] = None
    msg_create_time: Optional[str] = None
    msg_id: Optional[str] = None
    open_id: Optional[str] = None
    push: Optional[str] = None
    to_user_id: Optional[str] = None
