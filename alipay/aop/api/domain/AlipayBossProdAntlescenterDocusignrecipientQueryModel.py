#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlescenterDocusignrecipientQueryModel(AlipayModel):
    app_name: Optional[str] = None
    back_url: Optional[str] = None
    biz_no: Optional[str] = None
    email: Optional[str] = None
    recipient_id: Optional[str] = None
    sign_task_id: Optional[str] = None
    user_name: Optional[str] = None
