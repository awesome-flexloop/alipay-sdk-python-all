#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneLifemssageSingleSendModel(AlipayModel):
    out_biz_no: Optional[str] = None
    public_id: Optional[str] = None
    push_context: Optional[str] = None
    template_context: Optional[str] = None
    template_id: Optional[str] = None
    to_open_id: Optional[str] = None
    to_user_id: Optional[str] = None
