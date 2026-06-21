#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalAqdualchannelMsgSendModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    alipay_user_open_id: Optional[str] = None
    azr_msg_send: Optional[str] = None
    ext_info: Optional[str] = None
    msg_context: Optional[str] = None
    msg_create_time: Optional[str] = None
    msg_modified_time: Optional[str] = None
    org_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    template_code: Optional[str] = None
    user_card_no: Optional[str] = None
    user_card_type: Optional[str] = None
