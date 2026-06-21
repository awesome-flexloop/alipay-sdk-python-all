#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArrangementBaseVO(AlipayModel):
    app_id: Optional[str] = None
    arrangement_institution_code: Optional[str] = None
    arrangement_name: Optional[str] = None
    arrangement_no: Optional[str] = None
    arrangement_type: Optional[str] = None
    arrangement_version: Optional[str] = None
    channel_code: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_expired: Optional[str] = None
    gmt_invalid_due: Optional[str] = None
    gmt_sign: Optional[str] = None
    gmt_vald_due: Optional[str] = None
    gmt_vrsn: Optional[str] = None
    ip_role_id: Optional[str] = None
    last_moder: Optional[str] = None
    mark_type: Optional[str] = None
    memo: Optional[str] = None
    moder_type: Optional[str] = None
    pd_mark: Optional[str] = None
    prod_code: Optional[str] = None
    prod_name: Optional[str] = None
    prod_version: Optional[str] = None
    ps_code: Optional[str] = None
    ps_id: Optional[str] = None
    ps_name: Optional[str] = None
    status: Optional[str] = None
    template_prod_code: Optional[str] = None
    template_prod_version: Optional[str] = None
