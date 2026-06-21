#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtbankActivityAlertConfigInfo(AlipayModel):
    alert_value: Optional[str] = None
    app_id_list: Optional[str] = None
    budget_alert_notify_type: Optional[str] = None
    phone_no_list: Optional[str] = None
    write_off_rate_alert_value: Optional[str] = None
