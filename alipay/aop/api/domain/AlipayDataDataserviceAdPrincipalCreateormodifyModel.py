#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OuterAttachment import OuterAttachment
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdPrincipalCreateormodifyModel(AlipayModel):
    alipay_pid: Optional[str] = None
    attachment_list: Optional[List[OuterAttachment]] = None
    biz_token: Optional[str] = None
    principal_id: Optional[str] = None
    trade_id: Optional[str] = None
    user_id: Optional[str] = None
