#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcnyAddressInfo import EcnyAddressInfo
from alipay.aop.api.domain.UserBaseInfo import UserBaseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankEcnyEntwalletCreateModel(AlipayModel):
    act_ctl_info: Optional[UserBaseInfo] = None
    applicant_info: Optional[UserBaseInfo] = None
    beneficiary_address: Optional[EcnyAddressInfo] = None
    beneficiary_info: Optional[UserBaseInfo] = None
    contact_info: Optional[UserBaseInfo] = None
    ent_biz_addr: Optional[EcnyAddressInfo] = None
    ent_biz_scope: Optional[str] = None
    ent_cert_date_invalid: Optional[str] = None
    ent_cert_date_valid: Optional[str] = None
    ent_cert_file: Optional[str] = None
    ent_cert_no: Optional[str] = None
    ent_cert_type: Optional[str] = None
    ent_mcc: Optional[str] = None
    ent_name: Optional[str] = None
    ent_reg_cap: Optional[str] = None
    ent_tax_id: Optional[str] = None
    ent_type: Optional[str] = None
    ent_type_desc: Optional[str] = None
    legal_rep_info: Optional[UserBaseInfo] = None
    other_cert_files: Optional[str] = None
    other_cert_type: Optional[str] = None
    out_request_no: Optional[str] = None
    source_channel: Optional[str] = None
    super_legal_rep_info: Optional[UserBaseInfo] = None
