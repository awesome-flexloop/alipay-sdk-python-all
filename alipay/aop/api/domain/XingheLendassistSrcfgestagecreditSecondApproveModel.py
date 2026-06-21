#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistSrcfgestagecreditSecondApproveModel(AlipayModel):
    apply_no: Optional[str] = None
    gov_enter_cert_no: Optional[str] = None
    gov_enter_name: Optional[str] = None
    ip_id: Optional[str] = None
    leader_flag: Optional[str] = None
    out_bsn_no: Optional[str] = None
    out_review_result: Optional[str] = None
    prod_code: Optional[str] = None
    user_id_card: Optional[str] = None
    user_name: Optional[str] = None
    user_phone: Optional[str] = None
