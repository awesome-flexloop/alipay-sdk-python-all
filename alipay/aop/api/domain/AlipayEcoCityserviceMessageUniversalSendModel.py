#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UniversalKeyword import UniversalKeyword
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCityserviceMessageUniversalSendModel(AlipayModel):
    keyword_list: Optional[List[UniversalKeyword]] = None
    message_app_id: Optional[str] = None
    template_id: Optional[str] = None
    third_msg_id: Optional[str] = None
    user_id: Optional[str] = None
