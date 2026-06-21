#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseExternalaccountBindInitializeModel(AlipayModel):
    account_id: Optional[str] = None
    account_name: Optional[str] = None
    card_no: Optional[str] = None
    card_type: Optional[str] = None
    main_logon_id: Optional[str] = None
    wallet_id: Optional[str] = None
