#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AddressInfoKt import AddressInfoKt
from alipay.aop.api.domain.ContactInfoKt import ContactInfoKt
from alipay.aop.api.domain.IndustryQualificationInfoKt import IndustryQualificationInfoKt
from alipay.aop.api.domain.MerchantInvoiceInfoKt import MerchantInvoiceInfoKt
from alipay.aop.api.domain.SettleCardInfoKt import SettleCardInfoKt
from alipay.aop.api.domain.SiteInfoKt import SiteInfoKt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoEduKtZftschoolModifyModel(AlipayModel):
    biz_cards: Optional[List[SettleCardInfoKt]] = None
    business_address: Optional[AddressInfoKt] = None
    cert_image: Optional[str] = None
    cert_image_back: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    contact_infos: Optional[List[ContactInfoKt]] = None
    invoice_info: Optional[MerchantInvoiceInfoKt] = None
    isv_notify_url: Optional[str] = None
    legal_cert_back_image: Optional[str] = None
    legal_cert_front_image: Optional[str] = None
    legal_cert_no: Optional[str] = None
    legal_name: Optional[str] = None
    license_auth_letter_image: Optional[str] = None
    mcc: Optional[str] = None
    merchant_type: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_door_images: Optional[str] = None
    partner_name: Optional[str] = None
    partner_phone: Optional[str] = None
    partner_pid: Optional[str] = None
    qualifications: Optional[List[IndustryQualificationInfoKt]] = None
    school_name: Optional[str] = None
    school_type: Optional[str] = None
    service: Optional[str] = None
    service_phone: Optional[str] = None
    sign_time_with_isv: Optional[str] = None
    sites: Optional[List[SiteInfoKt]] = None
    status: Optional[str] = None
