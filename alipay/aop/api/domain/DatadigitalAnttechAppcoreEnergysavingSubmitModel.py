#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalAnttechAppcoreEnergysavingSubmitModel(AlipayModel):
    apply_date: Optional[str] = None
    company_uscc: Optional[str] = None
    heating_card_number: Optional[str] = None
    open_id: Optional[str] = None
    resident_id: Optional[str] = None
    submit_type: Optional[str] = None
    user_id: Optional[str] = None
