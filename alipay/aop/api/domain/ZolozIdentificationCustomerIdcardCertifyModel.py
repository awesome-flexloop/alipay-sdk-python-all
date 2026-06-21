#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusinessLicenseCertFileds import BusinessLicenseCertFileds
from alipay.aop.api.domain.CertFields import CertFields
from alipay.aop.api.domain.IdCardImg import IdCardImg
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozIdentificationCustomerIdcardCertifyModel(AlipayModel):
    biz_id: Optional[str] = None
    business_license_cert: Optional[BusinessLicenseCertFileds] = None
    cert: Optional[CertFields] = None
    idcard_img: Optional[IdCardImg] = None
    operater_id: Optional[str] = None
