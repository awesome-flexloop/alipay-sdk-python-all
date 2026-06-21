#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalNoSubscribeMsgSendArg import MedicalNoSubscribeMsgSendArg
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalNosubscribeMsgSendModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    msg_arg_list: Optional[List[MedicalNoSubscribeMsgSendArg]] = None
    out_msg_id: Optional[str] = None
    template_code: Optional[str] = None
    user_card_no: Optional[str] = None
    user_card_type: Optional[str] = None
