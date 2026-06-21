#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistSrcfgoventerAccessApproveModel(AlipayModel):
    cert_no: Optional[str] = None
    gov_enter_name: Optional[str] = None
    ip_id: Optional[str] = None
    out_bsn_no: Optional[str] = None
    prod_code: Optional[str] = None
