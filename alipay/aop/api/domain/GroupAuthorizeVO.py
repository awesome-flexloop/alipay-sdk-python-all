#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupAuthorizeVO(AlipayModel):
    authorize_id: Optional[str] = None
    login_id: Optional[str] = None
    open_id: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
