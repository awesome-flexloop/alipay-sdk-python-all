#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SendCodeResult import SendCodeResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCertificateCertificatetionSendcallbackModel(AlipayModel):
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    result_code: Optional[str] = None
    send_code_result_list: Optional[List[SendCodeResult]] = None
    user_id: Optional[str] = None
