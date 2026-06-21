#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsAutoAutoinsprodUserCertifyModel(AlipayModel):
    agent_id_card_name: Optional[str] = None
    agent_id_card_no: Optional[str] = None
    agent_open_id: Optional[str] = None
    agent_user_id: Optional[str] = None
    auth_cert_name: Optional[str] = None
    auth_cert_no: Optional[str] = None
