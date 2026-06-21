#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalSubscribeMsgSendArg import MedicalSubscribeMsgSendArg
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalSubscribemsgSendModel(AlipayModel):
    msg_arg_list: Optional[List[MedicalSubscribeMsgSendArg]] = None
    out_msg_id: Optional[str] = None
    template_code: Optional[str] = None
    to_open_id: Optional[str] = None
    to_user_id: Optional[str] = None
