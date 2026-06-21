#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MsgParams import MsgParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceBillMsgApplyModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    institution_id: Optional[str] = None
    msg_params: Optional[MsgParams] = None
    msg_type: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
